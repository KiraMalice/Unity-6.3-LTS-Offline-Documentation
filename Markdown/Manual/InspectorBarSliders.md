---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/InspectorBarSliders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/InspectorBarSliders.html"
source_sha256: c24f451074277e0eb82a5157eebd0e841a4e05bf4f345a7ee8c3482e688c2527
---

# Use bar sliders

A bar slider lets you allocate sections of a whole. For example, the [level of detail (LOD) Group component](class-LODGroup.md) uses a bar slider to define transitions between the levels. All levels together make up 100%.

To change allocations, drag the divider between two sections left or right. This changes both sections at the same time, but doesn’t change any other section.

Each section in a bar slider shows how far into the whole it reaches, indicated as a percentage. That percentage is the end point for the section, not the total allocation of that section. The last section is always 100%.

![The LOD Group bar, showing the percentage at the point where the divider last stopped.](../../uploads/Main/InspectorLODBarSlider.png)


The LOD Group bar, showing the percentage at the point where the divider last stopped.

## Additional resources

- [LOD Group component](class-LODGroup.md)
- [LODGroup](../ScriptReference/LODGroup.md)
- [Use components](UsingComponents.md)
- [Create components with scripts](CreatingComponents.md)
