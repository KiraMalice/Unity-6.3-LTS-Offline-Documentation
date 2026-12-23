---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Viewpoint_1.CreateVisualElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Viewpoint_1.CreateVisualElement.html"
source_sha256: 929436e4ccac896bce44ba8e300ad6460fe7d970b5eaba6c9f67807dfbe59f58
---

# [Viewpoint<T0>](Viewpoint_1.md).CreateVisualElement

## Declaration

```csharp
public UIElements.VisualElement CreateVisualElement();
```

### Returns

**VisualElement**
The VisualElement to attach to the Cameras Overlay when the associated camera is active.

### Description

CreateVisualElement is called when a Viewpoint is selected in the Cameras Overlay.

Viewpoint sends visual information directly on to the Cameras overlay. Provide a reference of an instance of VisualElement and it attaches underneath the Cameras overlay toolbar when a Camera is being looked through.
