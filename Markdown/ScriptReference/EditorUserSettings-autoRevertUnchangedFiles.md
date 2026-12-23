---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserSettings-autoRevertUnchangedFiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserSettings-autoRevertUnchangedFiles.html"
source_sha256: 034a5907758ba2fd39922042721f8bdee23a6dd9dbe08c7a3bb9b0d901f65219
---

# [EditorUserSettings](EditorUserSettings.md).autoRevertUnchangedFiles

## Declaration

```csharp
public static bool autoRevertUnchangedFiles;
```

### Description

Automatically reverts files that were checked out during asset import but have no actual content changes.

When enabled, Unity defers reverting until the asset database postprocess callback after the import cycle completes. This keeps the pending changelist free of incidental import-time checkouts. It relies on the version control provider's server-side content hash verification (where supported, like in Perforce), ensuring that manually checked-out files with real edits are preserved.
