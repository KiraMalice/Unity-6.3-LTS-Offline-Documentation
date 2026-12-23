---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/2d-renderer-urp-sorting-workflows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/2d-renderer-urp-sorting-workflows.html"
source_sha256: c76b9c9fe5a0795fc1fcd03e41e18d6bf56f285b7af6f0fda4d5680194b41f73
---

# Sort 3D GameObjects with 2D sprites

Sort 3D GameObjects with 2D sprites in the same scene.

When you enable the **Sort as 2D** property, if 3D meshes have the same depth, Unity renders them like overlapping 2D sprites instead of intersecting meshes.

Follow these steps:

1. Add a [Sorting Group](../sprite/sorting-group/sorting-group-landing) component to the 3D GameObject.
2. Enable **Sort as 2D** in the **Sorting Group** property settings.
3. Assign [Sorting Layers and Order in Layer](../2d-renderer-sorting.md#sortlayer) values to determine the 3D renderer’s position in the render queue.

**Important:** Enabling the **Sort as 2D** setting clears the object’s depth information which means you cannot use it with depth-based post-processing effects. If you want to use these kind of effects, use Unity’s default behavior that renders sprites and meshes based on their [world-space depth](../2d-renderer-sorting.md#cameradistance).

## Additional resources

- [2D Renderer sorting](../2d-renderer-sorting.md)
- [Sorting groups](../sprite/sorting-group/sorting-group-landing)
