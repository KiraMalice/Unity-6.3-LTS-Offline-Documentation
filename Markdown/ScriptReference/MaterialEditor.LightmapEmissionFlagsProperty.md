---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditor.LightmapEmissionFlagsProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditor.LightmapEmissionFlagsProperty.html"
source_sha256: 631a839d0bfb63c654656cf51637aef4f4e3af7de385430e91e423c8829ac5ab
---

# [MaterialEditor](MaterialEditor.md).LightmapEmissionFlagsProperty

## Declaration

```csharp
public void LightmapEmissionFlagsProperty(int indent,
bool enabled);
```

## Declaration

```csharp
public void LightmapEmissionFlagsProperty(int indent,
bool enabled,
bool ignoreEmissionColor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| indent | Level of indentation for the property. |
| enabled | True if emission is enabled for the material, false otherwise. |
| ignoreEmissionColor | True if property should always be displayed. |

### Description

Draws the UI for setting the global illumination flag of a material.
