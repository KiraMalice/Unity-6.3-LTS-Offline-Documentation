---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.BuildSummary.GetSubtarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.BuildSummary.GetSubtarget.html"
source_sha256: 9c6545ada0e8c45e8e16db6bcb99d273c91574c4b4cd368106631d9e2c1a330c
---

# [BuildSummary](Build.Reporting.BuildSummary.md).GetSubtarget

## Declaration

```csharp
public T GetSubtarget();
```

### Returns

**T**
Returns the subtarget value.

### Description

The subtarget that the build was created for.

Valid values for type T are [StandaloneBuildSubtarget](StandaloneBuildSubtarget.md), [PS4BuildSubtarget](PS4BuildSubtarget.md) and [XboxBuildSubtarget](XboxBuildSubtarget.md)
