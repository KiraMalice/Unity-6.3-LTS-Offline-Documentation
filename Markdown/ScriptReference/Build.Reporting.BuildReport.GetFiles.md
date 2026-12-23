---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Reporting.BuildReport.GetFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Reporting.BuildReport.GetFiles.html"
source_sha256: c470b5d3adbdcc2d897b9bfc0e0bf3aba098f34d35ec3e69948c0d48efd23dcb
---

# [BuildReport](Build.Reporting.BuildReport.md).GetFiles

## Declaration

```csharp
public BuildFile[] GetFiles();
```

### Returns

**BuildFile[]**
An array of all the files output by the build process.

### Description

Returns an array of all the files output by the build process.

The returned array is a copy and this method execution length scales linearly with number of files.
