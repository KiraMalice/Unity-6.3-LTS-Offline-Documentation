---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings-useLegacyDetailDistribution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings-useLegacyDetailDistribution.html"
source_sha256: 09dd222d0c4d3ee40b8e01ad6642adc2e4131edbbffaf6be3cc41876929df6e0
---

# [QualitySettings](QualitySettings.md).useLegacyDetailDistribution

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static bool useLegacyDetailDistribution;
```

### Description

Use the legacy pre-2022.2 algorithm for distributing details on terrain.

If set, this uses the algorithm for details distribution used before Unity 2022.2. Only use this if you want exact details placement parity for a project created prior to Unity 2022.2. The algorithm in 2022.2 results in more even coverage, and you can control it more easily.
