---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.BuildStep-depth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.BuildStep-depth.html"
source_sha256: 27bb8f418cdf2498d8acc6039d0839d39d6af3579bcd435b9369ef1b2c86a834
---

# [BuildStep](Build.Reporting.BuildStep.md).depth

## Declaration

```csharp
public int depth;
```

### Description

The nesting depth of the build step.

The build process is broken down into steps, and steps may themselves be broken down into sub-steps recursively. The nesting depth indicates how many higher-level build steps enclose this step. The step that represents the overall build process has depth 0, the sub-steps of that step have depth 1, and so on.
