---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ManagedStrippingLevel.Medium.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ManagedStrippingLevel.Medium.html"
source_sha256: 20c98d7536824dd8dde5351b2a9fe965a2219a5b3fafa8081d76a685c652dd3b
---

# [ManagedStrippingLevel](ManagedStrippingLevel.md).Medium

## Declaration

```csharp

```

### Description

Run UnityLinker in a less conservative mode than Low. This will further reduce code size beyond what Low can achieve. However, this additional reduction may come with tradeoffs. Possible side effects may include, having to maintain a custom link.xml file, and some reflection code paths may not behave the same.
