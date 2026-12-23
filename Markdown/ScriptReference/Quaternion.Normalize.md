---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Quaternion.Normalize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Quaternion.Normalize.html"
source_sha256: c729acf250e869f1b10f0b35070078eee2ad848154084fcbb74e270c1901ada2
---

# [Quaternion](Quaternion.md).Normalize

[Switch to Manual](../Manual/class-Quaternion.md "Go to Quaternion Component in the Manual")

## Declaration

```csharp
public static Quaternion Normalize(Quaternion q);
```

### Description

Converts this quaternion to a quaternion with the same orientation but with a magnitude of 1.0.

Note that this method changes the current quaternion. If you
want to keep the current quaternion unchanged, use the [normalized](Quaternion-normalized.md) property instead.  
  
If this quaternion is too small to be normalized it will be set to [Quaternion.identity](Quaternion-identity.md).  
  
Additional resources: [normalized](Quaternion-normalized.md) variable.
