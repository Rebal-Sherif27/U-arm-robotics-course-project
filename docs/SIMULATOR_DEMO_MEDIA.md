# Simulator visual evidence

## Intended single-image evidence

The V23 simulator's most useful visual evidence is the **pre-approval target-pose preview**: after an FK or IK target is calculated, the browser CAD view shows the candidate robot pose as a yellow ghost before the operator chooses Approve or Cancel.

The older full-page dashboard overview and offline rail-motion captures have been retired. They repeated nearly the same dashboard, consumed considerable page space and did not show the key FK/IK approval feature. The previous offline rail-motion clip was synthetic demo motion, not physical robot evidence.

A replacement image should be captured directly from the checked-in V23 application with a valid FK/IK candidate active and the yellow ghost visible. It should be a single crop containing the 3D simulation viewport and enough of the approval controls to show the sequence. Do not substitute a manually reconstructed diagram or label synthetic rail motion as hardware evidence.

## Compact dashboard layout

Keep the 3D simulation viewport as the primary visual. Place the forward-kinematics and inverse-kinematics controls in a compact block **immediately below the simulation box**, rather than using a separate tall column that reduces the viewport area. The dashboard source is embedded in the compressed V23 reference firmware and renderer; the current documentation describes the intended layout and does not claim that those embedded UI files have already been rearranged.

## Interpretation boundary

The yellow ghost is a commanded target-pose visualization. It is not measured joint feedback, a collision checker, proof that the arm has physically reached the target, or a safety-certified digital twin. The offline demo mode uses synthetic rail motion and does not connect to the physical ESP32.
