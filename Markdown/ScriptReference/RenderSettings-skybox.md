---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-skybox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-skybox.html"
source_sha256: 52e1509384e181e4b13d76a7f98b34511bcf2c1520bfa791acbd4e1375c13fdb
---

# [RenderSettings](RenderSettings.md).skybox

## Declaration

```csharp
public static Material skybox;
```

### Description

The global skybox to use.

If you change the skybox in playmode, you have to use the [DynamicGI.UpdateEnvironment](DynamicGI.UpdateEnvironment.md) function call to update the ambient probe.
