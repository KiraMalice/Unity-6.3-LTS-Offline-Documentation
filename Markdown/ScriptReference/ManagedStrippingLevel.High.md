---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ManagedStrippingLevel.High.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ManagedStrippingLevel.High.html"
source_sha256: 13daab8e90a75ea8ab3f8e3d25edce118b608a51469ac7428c718e1586e4acac
---

# [ManagedStrippingLevel](ManagedStrippingLevel.md).High

## Declaration

```csharp

```

### Description

UnityLinker will strip as much as possible. This will further reduce code size beyond what Medium can achieve. However, this additional reduction may come with tradeoffs. Possible side effects may include, managed code debugging of some methods may no longer work. You may need to maintain a custom link.xml file, and some reflection code paths may not behave the same.
