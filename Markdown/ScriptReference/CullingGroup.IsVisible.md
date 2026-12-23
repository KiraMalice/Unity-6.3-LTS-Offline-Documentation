---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.IsVisible.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.IsVisible.html"
source_sha256: e3ed52af9b579479835d3001bf6e463668e3a4f97be2c7445c56aa0e5f91cf22
---

# [CullingGroup](CullingGroup.md).IsVisible

## Declaration

```csharp
public bool IsVisible(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the bounding sphere. |

### Returns

**bool**
True if the sphere is visible; false if it is invisible.

### Description

Returns true if the bounding sphere at index is currently visible from any of the contributing cameras.

Note that this method uses the most recently computed visibility states. Visibility is updated immediately before rendering, so using this method in Update/LateUpdate will provide results based on calculations from the previous frame.
