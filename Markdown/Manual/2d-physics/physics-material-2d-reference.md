---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/physics-material-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/physics-material-2d-reference.html"
source_sha256: 1935d34f3083550ec31f2c710988106caddb7367f15f0e740944f352b3efa68d
---

# Physics Material 2D reference

Use a **Physics Material 2D** to adjust the friction and bounce that occur between 2D physics objects when they collide.

For more information on game physics, refer to [3D Physics](../PhysicsSection.md).

## Use a Physics Material 2D

To create a Physics Material 2D, go to **Assets** > **Create** > **2D** > **Physics Material 2D**.

To use your Physics Material 2D, assign it to the **Material** property of a [Collider 2D](collider/collider-2d-landing.md) or [Rigidbody 2D](rigidbody/rigidbody-2d-landing.md) component.

**Note:** The equivalent asset in 3D physics is referred to as a **Physics Material**.

## Properties

A Physics Material 2D contains the following properties.

| **Property** | **Description** |
| --- | --- |
| **Friction** | Sets the coefficient of friction for this collider. |
| **Bounciness** | Sets the degree to which collisions rebound from the surface. A value of 0 indicates no bounce while a value of 1 indicates a perfect bounce with no loss of energy. |
| **Friction Combine** | Defines how to combine both material friction values when two colliders interact. The options are:  - **Average**: Uses the average of the two values. - **Mean** (Default): Uses the mean of the two values. - **Multiply**: Multiplies the two values together. - **Minimum**: Uses the smaller value. - **Maximum**: Uses the larger value. |
| **Bounce Combine** | Defines how to combine both material bounciness values when two colliders interact. The options are:  - **Average**: Uses the average of the two values. - **Mean**: Uses the mean of the two values. - **Multiply**: Multiplies the two values together. - **Minimum**: Uses the smaller value. - **Maximum** (Default): Uses the larger value. |

PhysicsMaterial2D
