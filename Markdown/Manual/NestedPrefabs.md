---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/NestedPrefabs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/NestedPrefabs.html"
source_sha256: 9191722608c90cb41479784d64032aa9bb071d285fff2437b68abc14ec1785ef
---

# Nest prefab instances in other prefabs

You can include prefab instances inside other prefabs. Prefab instances included in other prefabs are called nested prefabs. Nested prefabs keep their links to their own prefab assets, while also forming part of another prefab asset.

You can add nested prefabs in [prefab editing mode](EditingInPrefabMode.md), or from the Hierarchy view.

## Add a nested prefab in prefab editing mode

1. Select the prefab you want to edit, and open [prefab editing mode](EditingInPrefabMode.md).
2. Drag another prefab into the Hierarchy or Scene view. You can also add any overrides to these prefab instances.

## Add a nested prefab from the Hierarchy

You can add a prefab instance as a child of another prefab in the Hierarchy view.

1. In the Hierarchy, select the dropdown arrow next to the prefab you want to edit.
2. Drag a prefab from the Project window into the prefab’s hierarchy.

![An enemy bot variant prefab, with a nested Weapon Blaster prefab, and a recently added Banana prefab override.](../../uploads/Main/prefabs-nested-hierarchy.png)


An enemy bot variant prefab, with a nested Weapon Blaster prefab, and a recently added Banana prefab override.

The nested prefab is applied as an [override](PrefabInstanceOverrides.md) to the parent prefab asset, indicated by a green plus icon. You can optionally apply these override changes permanently to the parent prefab asset. For more information, refer to [Apply overrides to the prefab asset](PrefabInstanceOverrides.md#apply-overrides-to-the-prefab-asset).

## Additional resources

- [Edit prefab assets](EditingInPrefabMode.md)
- [Create prefabs](CreatingPrefabs.md)
- [Create variations of prefabs](PrefabVariants.md)
- [YAML serialization of prefabs](yaml-prefab-serialization.md)
