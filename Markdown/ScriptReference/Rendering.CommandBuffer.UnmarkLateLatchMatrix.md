---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.UnmarkLateLatchMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.UnmarkLateLatchMatrix.html"
source_sha256: 7e61e0df35c660ea06adc1fc2e7c12b0870aca4907842001f682d23781569559
---

# [CommandBuffer](Rendering.CommandBuffer.md).UnmarkLateLatchMatrix

## Declaration

```csharp
public void UnmarkLateLatchMatrix(Rendering.CameraLateLatchMatrixType matrixPropertyType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| matrixPropertyType | Camera matrix property type to be unmarked for late latching. |

### Description

Unmark a global shader property for late latching. After unmarking, the shader property will no longer be late latched. This function is intended for the Universal Render Pipeline (URP) to specify late latched shader properties.
