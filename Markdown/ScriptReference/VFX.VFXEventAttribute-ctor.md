---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute-ctor.html"
source_sha256: b40abe808658dfe529f0a5b8632a15e0220778c7278cc875cb6f8905d55a3222
---

# VFXEventAttribute Constructor

## Declaration

```csharp
public VFXEventAttribute(VFX.VFXEventAttribute original);
```

### Parameters

| Parameter | Description |
| --- | --- |
| original | The source VFXEventAttribute to copy from. |

### Description

The copy constructor for the VFXEventAttribute class.

The default constructor is private. Only instantiate this class from the method [VisualEffect.CreateVFXEventAttribute](VFX.VisualEffect.CreateVFXEventAttribute.md) or with this copy constructor.
