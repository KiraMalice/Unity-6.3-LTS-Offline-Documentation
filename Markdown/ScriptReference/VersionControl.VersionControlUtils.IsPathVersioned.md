---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.VersionControlUtils.IsPathVersioned.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.VersionControlUtils.IsPathVersioned.html"
source_sha256: a271756fb29695dbce6042012a445eaa1a32f4d1a68de7a0cf3353bbfaf8d3ac
---

# [VersionControlUtils](VersionControl.VersionControlUtils.md).IsPathVersioned

## Declaration

```csharp
public static bool IsPathVersioned(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Path to the file. |

### Returns

**bool**
**true** if the file should be tracked by VCS. **false** otherwise.

### Description

Allows you to check whether the specified file is tracked by version control.

For example, files in your Assets folder are usually tracked, while files in your Library folder are not.
