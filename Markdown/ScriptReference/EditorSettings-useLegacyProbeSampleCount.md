---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-useLegacyProbeSampleCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-useLegacyProbeSampleCount.html"
source_sha256: f00e0602293508ba35dfcb00153fccd8acd881afad04bc939acc9ca10dbaea2a
---

# [EditorSettings](EditorSettings.md).useLegacyProbeSampleCount

## Declaration

```csharp
public static bool useLegacyProbeSampleCount;
```

### Description

Enable the legacy fixed sample counts for baking Light Probes with Progressive Lightmapper.

The fixed sample counts are: 64 direct samples, 2048 indirect samples and 2048 environment samples. Disabling this ties the Light Probe sample counts to the sample counts specified for lightmaps. When disabled a multiplier is provided in the lighting settings to be able to use more samples for Light Probes. This is because a Light Probe covers a larger area than a lightmap texel so generally needs more samples to converge.
