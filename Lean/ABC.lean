import Std

namespace Physmatoscopeia

-- ABC II, equations (6) and (7). The variables are integers.
theorem frey_c4 (a b : Int) :
    (4 * (b - a))^2 + 48 * a * b = 16 * ((a + b)^2 - a * b) := by
  grind

-- The difference from the lower quadratic bound is a square.
theorem lower_gap (a b : Int) :
    16 * (a^2 + a*b + b^2) - 12 * (a+b)^2 = 4 * (a-b)^2 := by
  grind

-- ABC II, equation (24), with h the digit increment.
theorem lift_identity (b h : Int) :
    (b+h)^2 + (b+h) + 1 = b^2 + b + 1 + h*(2*b+1) + h^2 := by
  grind

-- ABC II, equation (37).
theorem second_triple (n : Int) :
    1 + (n^2 - 1) + (n^2 - 1)^2 = n^4 - n^2 + 1 := by
  grind

end Physmatoscopeia
