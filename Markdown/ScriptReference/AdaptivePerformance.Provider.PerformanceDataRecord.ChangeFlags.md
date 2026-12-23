---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.ChangeFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.PerformanceDataRecord.ChangeFlags.html"
source_sha256: 5e535c29811ae9f34ce08e6324e9f8a0d4daf039f5b4adfbda8cb9f85513f4fa
---

# [PerformanceDataRecord](AdaptivePerformance.Provider.PerformanceDataRecord.md).ChangeFlags

## Declaration

```csharp
public AdaptivePerformance.Provider.Feature ChangeFlags;
```

### Description

A bitset of features which indicate if their value changed in the last frame or at startup.
Unsupported features will never change.
Fields not changing always have valid data as long as its capability is supported.
