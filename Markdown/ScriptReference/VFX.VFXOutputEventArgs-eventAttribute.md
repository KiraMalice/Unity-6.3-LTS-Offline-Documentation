---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXOutputEventArgs-eventAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXOutputEventArgs-eventAttribute.html"
source_sha256: cdd72ec7c03965297904f8777cfefb180f0141fd1525e899bc38df64ac527805
---

# [VFXOutputEventArgs](VFX.VFXOutputEventArgs.md).eventAttribute

## Declaration

```csharp
public VFX.VFXEventAttribute eventAttribute;
```

### Description

Stores the current event attribute.

If you need to store this object, use the copy constructor of [VFXEventAttribute](VFX.VFXEventAttribute.md) or retrieve the value immediately. This is necessary because Unity recycles this object.
