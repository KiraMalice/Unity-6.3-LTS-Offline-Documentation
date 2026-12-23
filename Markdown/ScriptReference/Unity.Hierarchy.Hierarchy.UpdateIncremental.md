---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.UpdateIncremental.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.UpdateIncremental.html"
source_sha256: 52f2fc4142602ec28786e74637dd51e764fe307be4f1ae827e27bc16a10cca05
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).UpdateIncremental

## Declaration

```csharp
public bool UpdateIncremental();
```

### Returns

**bool**
`true` if additional invocations are needed to complete the update, `false` otherwise.

### Description

Updates the hierarchy incrementally, executing one pending change in the command list.
