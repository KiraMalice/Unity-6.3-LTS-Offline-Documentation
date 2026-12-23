---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.CameraTransformWorldToPanel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.CameraTransformWorldToPanel.html"
source_sha256: aea93774d6e8709517afae21dfec60349c2027b328cc8fecc5cd95da32ae0744
---

# [RuntimePanelUtils](UIElements.RuntimePanelUtils.md).CameraTransformWorldToPanel

## Declaration

```csharp
public static Vector2 CameraTransformWorldToPanel(UIElements.IPanel panel,
Vector3 worldPosition,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The local coordinates reference panel. |
| worldPosition | The world position to transform. |
| camera | The Camera used for internal WorldToScreen transformation. |

### Returns

**Vector2**
A position in panel coordinates that corresponds to the provided world position.

### Description

Transforms a world absolute position to its equivalent local coordinate on given panel,
using provided camera for internal WorldToScreen transformation.
