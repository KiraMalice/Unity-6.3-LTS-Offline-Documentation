---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserSettings-allowAsyncStatusUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserSettings-allowAsyncStatusUpdate.html"
source_sha256: 4a2b951de2b02bc2673f65350d837201faa737051e69b2834ab1e45aa7251467
---

# [EditorUserSettings](EditorUserSettings.md).allowAsyncStatusUpdate

## Declaration

```csharp
public static bool allowAsyncStatusUpdate;
```

### Description

Allow version control status updates to be performed asynchronously.

When enabled, version control status updates are performed asynchronously in the background. This can improve Editor responsiveness when working with large projects under version control, but might result in status icons being temporarily out of date.
