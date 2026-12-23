---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider-hasRevertUnchangedSupport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider-hasRevertUnchangedSupport.html"
source_sha256: 7e89df5ce8708b5f87f318c05f905a5227c0448b6bdbc0d193936b57781d19ab
---

# [Provider](VersionControl.Provider.md).hasRevertUnchangedSupport

## Declaration

```csharp
public static bool hasRevertUnchangedSupport;
```

### Description

Checks whether the currently active version control provider supports the Revert Unchanged operation.

Returns true if the active version control plugin (such as Perforce) can determine server-side if a checked-out file's content is unchanged. This is used internally to conditionally display the Auto Revert Unchanged Files setting in the Version Control Project Settings.
