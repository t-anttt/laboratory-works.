#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

// Объект уравнения хранит коэффициенты и умеет находить действительные корни.
class BiquadraticEquation {
private:
    double a_;
    double b_;
    double c_;

    // Если t = x^2, то t < 0 не даёт действительных x.
    static void addRootsFromT(double t, std::vector<double>& roots) {
        if (t < 0.0) {
            return;
        }
        if (t == 0.0) {
            roots.push_back(0.0);
            return;
        }
        double x = std::sqrt(t);
        roots.push_back(-x);
        roots.push_back(x);
    }

public:
    // Конструктор: создаёт объект и сохраняет коэффициенты.
    BiquadraticEquation(double a, double b, double c)
        : a_(a), b_(b), c_(c) {}

    double discriminant() const {
        return b_ * b_ - 4.0 * a_ * c_;
    }

    bool hasInfinitelyManyRoots() const {
        return a_ == 0.0 && b_ == 0.0 && c_ == 0.0;
    }

    bool isDegenerate() const {
        return a_ == 0.0;
    }

    // Находим все РАЗЛИЧНЫЕ действительные корни.
    std::vector<double> solve() const {
        std::vector<double> roots;

        if (a_ == 0.0) {
            // Вырожденный случай: B*x^2 + C = 0.
            if (b_ != 0.0) {
                addRootsFromT(-c_ / b_, roots);
            }
        } else {
            // Замена t = x^2 превращает уравнение в A*t^2 + B*t + C = 0.
            const double d = discriminant();
            if (d >= 0.0) {
                const double sqrtD = std::sqrt(d);
                addRootsFromT((-b_ + sqrtD) / (2.0 * a_), roots);
                if (d != 0.0) {
                    addRootsFromT((-b_ - sqrtD) / (2.0 * a_), roots);
                }
            }
        }

        std::sort(roots.begin(), roots.end());
        roots.erase(std::unique(roots.begin(), roots.end()), roots.end());
        return roots;
    }

    void printResult() const {
        std::cout << "Уравнение: " << a_ << "*x^4 + (" << b_
                  << ")*x^2 + (" << c_ << ") = 0\n";

        if (isDegenerate()) {
            std::cout << "A = 0: уравнение сводится к B*x^2 + C = 0.\n";
        } else {
            std::cout << "Дискриминант D = " << discriminant() << "\n";
        }

        if (hasInfinitelyManyRoots()) {
            std::cout << "Любое действительное x является корнем.\n";
            return;
        }

        const auto roots = solve();
        if (roots.empty()) {
            std::cout << "Действительных корней нет.\n";
            return;
        }

        std::cout << "Действительные корни:\n";
        for (std::size_t i = 0; i < roots.size(); ++i) {
            // Для удобства заменяем -0 на 0.
            const double x = (roots[i] == 0.0) ? 0.0 : roots[i];
            std::cout << "x" << (i + 1) << " = " << x << "\n";
        }
    }
};

// Отдельный класс отвечает только за корректный ввод коэффициентов.
class CoefficientInput {
private:
    static bool tryParse(const std::string& text, double& number) {
        try {
            std::size_t length = 0;
            double candidate = std::stod(text, &length);
            // Допускаем пробелы в конце, но не посторонние символы.
            if (text.find_first_not_of(" \t\r\n", length) != std::string::npos) {
                return false;
            }
            if (!std::isfinite(candidate)) {
                return false;
            }
            number = candidate;
            return true;
        } catch (const std::invalid_argument&) {
            return false;
        } catch (const std::out_of_range&) {
            return false;
        }
    }

public:
    // Сначала проверяем аргумент командной строки, затем при необходимости спрашиваем.
    static double read(const std::string& name, int argumentIndex,
                       int argc, char* argv[]) {
        double number = 0.0;
        if (argumentIndex < argc) {
            if (tryParse(argv[argumentIndex], number)) {
                return number;
            }
            std::cout << "Некорректный коэффициент " << name
                      << " в командной строке.\n";
        }

        while (true) {
            std::cout << "Введите коэффициент " << name << ": ";
            std::string text;
            if (!std::getline(std::cin, text)) {
                throw std::runtime_error("Ввод прерван.");
            }
            if (tryParse(text, number)) {
                return number;
            }
            std::cout << "Ошибка: введите действительное число, например 1 или -5.\n";
        }
    }
};

int main(int argc, char* argv[]) {
    try {
        const double a = CoefficientInput::read("A", 1, argc, argv);
        const double b = CoefficientInput::read("B", 2, argc, argv);
        const double c = CoefficientInput::read("C", 3, argc, argv);

        BiquadraticEquation equation(a, b, c);
        std::cout << std::setprecision(10);
        equation.printResult();
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "Ошибка: " << error.what() << '\n';
        return 1;
    }
}
