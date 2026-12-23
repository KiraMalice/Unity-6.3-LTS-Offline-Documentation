---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetInts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetInts.html"
source_sha256: 34b283c5eeaa39c2d648a91bd73c5eea600e03b3d1c54515e91f9924d75d3eaa
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetInts

## Declaration

```csharp
public void SetInts(string name,
params int[] values);
```

## Declaration

```csharp
public void SetInts(int nameID,
params int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| values | The int array to set. |

### Description

Sets the values for a int array uniform.
