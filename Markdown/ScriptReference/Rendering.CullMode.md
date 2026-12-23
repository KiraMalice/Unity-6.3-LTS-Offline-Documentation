---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullMode.html"
source_sha256: 79054d93f30bf2549326da43324caacf95b02c67cfa308054ae11754ca0aa53a
---

# CullMode

enumeration

## Declaration

```csharp

```

### Description

Determines which faces Unity culls.

The following example shows how to use this enum to set the culling mode of a GameObject from a C# script.  
  
 Use the following code in your shader to declare the `_Cull` property that you can change from a C# script:

```csharp
                        Shader "Example/SetCullMode"
                        {
                            Properties
                            {
                                [Enum(UnityEngine.Rendering.CullMode)] _Cull ("Cull", Integer) = 1
                            }
                            SubShader
                            {
                                Cull [_Cull]
                                // Insert your shader code here
                            }
                        }
```

In a C# script, use the following code to change the `CullMode` property:

```csharp
                        public void SetCullMode()
                        {
                            _material.SetInteger("_Cull", (int)UnityEngine.Rendering.CullMode.Back);
                        }
```

### Properties

| Property | Description |
| --- | --- |
| [Off](Rendering.CullMode.Off.md) | Disable culling. |
| [Front](Rendering.CullMode.Front.md) | Cull front-facing geometry. |
| [Back](Rendering.CullMode.Back.md) | Cull back-facing geometry. |
