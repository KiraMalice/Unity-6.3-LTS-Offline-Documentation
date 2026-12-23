---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.SyncAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.SyncAll.html"
source_sha256: 6d53c8be68404acd9b84ef2be1fd8024fce3c7b2bb4d9674d1e9a486316ecf97
---

# [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md).SyncAll

## Declaration

```csharp
public void SyncAll();
```

### Description

Unity calls this function during initialization in order to sync the Project. This is different from [SyncIfNeeded](Unity.CodeEditor.IExternalCodeEditor.SyncIfNeeded.md) in that it does not get a list of changes.

Another workflow where this is used is from the menu "Assets/Open C# Project", which will make a call to this function before a call to [OpenProject](Unity.CodeEditor.IExternalCodeEditor.OpenProject.md) is made.
