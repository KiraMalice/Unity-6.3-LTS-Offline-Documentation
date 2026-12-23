---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.DeleteChangeSets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.DeleteChangeSets.html"
source_sha256: 6969af6b4c23ec74f686c502f3dcdc64c208bd0e19e6b4fd69f3744d44f36409
---

# [Provider](VersionControl.Provider.md).DeleteChangeSets

## Declaration

```csharp
public static VersionControl.Task DeleteChangeSets(VersionControl.ChangeSets changesets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changesets | List of changetsets to delete. |

### Description

Starts a task that will attempt to delete the given changesets.

Before the task can delete all of the given changesets, they must be empty.
