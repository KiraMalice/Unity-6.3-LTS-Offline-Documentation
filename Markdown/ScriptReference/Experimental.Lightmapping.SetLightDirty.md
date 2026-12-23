---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Lightmapping.SetLightDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Lightmapping.SetLightDirty.html"
source_sha256: 55cc067ad6e92eea976dcd6a8bf6b9547292866c4020ea5ba5f53d889e0b2abc
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Lightmapping](Experimental.Lightmapping.md).SetLightDirty

## Declaration

```csharp
public static void SetLightDirty(Light light);
```

### Parameters

| Parameter | Description |
| --- | --- |
| light | The light to set as dirty. |

### Description

Manually sets a light as dirty.

Use this method to extend the Editor's capabilities so that it can track changes to Additional Light Data components which Scriptable Render Pipelines such as URP and HDRP attach to Lights. If you do not call this method, the Editor is not aware of these Additional Light Data components. Also see the documentation for Experimental.GlobalIllumination.Lightmapping.RequestLightsDelegate, which is the method the Editor uses to track all changes to lights, including those for Built-In Render Pipeline components.
