---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.StrippingInfo-includedModules.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.StrippingInfo-includedModules.html"
source_sha256: 193f6bbb984b50b678f5a87842cea9b70ec23c600dfe83e0c18112203610de75
---

# [StrippingInfo](Build.Reporting.StrippingInfo.md).includedModules

## Declaration

```csharp
public IEnumerable<string> includedModules;
```

### Description

The native engine modules that were included in the build.

You can pass each of these to [StrippingInfo.GetReasonsForIncluding](Build.Reporting.StrippingInfo.GetReasonsForIncluding.md) to obtain information about what caused a module to be included in the build.
