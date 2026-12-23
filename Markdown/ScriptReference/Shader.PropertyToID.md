---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.PropertyToID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.PropertyToID.html"
source_sha256: ff4b3cf350f813156e6d9e3a7048340d622f626ebf60fe3bd3f422244ff7cc49
---

# [Shader](Shader.md).PropertyToID

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static int PropertyToID(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Shader property name. |

### Returns

**int**
Unique integer for the name.

### Description

Gets unique identifier for a shader property name.

Using property identifiers is more efficient than passing strings to all material property functions. For example if you are calling [Material.SetColor](Material.SetColor.md) a lot, or using [MaterialPropertyBlock](MaterialPropertyBlock.md), then it is better to get the identifiers of the properties you need just once.  
  
Each name of shader property (for example, `_MainTex` or `_Color`) is assigned an unique
integer number in Unity, that stays the same for the whole game. The numbers will not be the same between different runs of the game or between machines, so do not store them or send them over network.  
  
Additional resources: [Material](Material.md), [MaterialPropertyBlock](MaterialPropertyBlock.md).
