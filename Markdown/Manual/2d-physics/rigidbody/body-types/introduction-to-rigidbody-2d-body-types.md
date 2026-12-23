---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/rigidbody/body-types/introduction-to-rigidbody-2d-body-types.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/rigidbody/body-types/introduction-to-rigidbody-2d-body-types.html"
source_sha256: 78f8fa3819bb8792b1999810fb8107078e71aee4ce14766dbc47bd499c537af3
---

# Introduction to Rigidbody 2D body types

There are three options for Body Type which define the behavior of the Rigidbody 2D. Any Collider 2D attached to that Rigidbody 2D inherits the Rigidbody 2D’s Body Type as well.

The selected Body Type defines the Rigidbody 2D’s movement behavior (position and rotation) and Collider interactions. When a Body Type changes, Unity recalculates various mass-related internal properties, and all existing contacts for the Collider 2Ds attached to the Rigidbody 2D need to be re-evaluated during the GameObject’s next FixedUpdate. Depending on how many contacts and Collider 2Ds are attached to the body, changing the Body Type can cause variations in performance.

The properties of the Rigidbody 2D component in its Inspector window differs depending on which Body Type you have selected.
