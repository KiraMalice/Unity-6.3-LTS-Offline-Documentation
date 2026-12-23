---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.html"
source_sha256: 208c2c7fb5446a915a22e76ad370fe4fe6a620288157fed2127b43f6eab2769e
---

# IExternalCodeEditor

interface in
Unity.CodeEditor

## Declaration

```csharp

```

### Description

Defines the responsibilities of handling external script editor integration into UnityEditor.

### Properties

| Property | Description |
| --- | --- |
| [Installations](Unity.CodeEditor.IExternalCodeEditor.Installations.md) | Provide the editor with a list of known and supported editors that this instance supports. |

### Public Methods

| Method | Description |
| --- | --- |
| [Initialize](Unity.CodeEditor.IExternalCodeEditor.Initialize.md) | Callback to the IExternalCodeEditor when it has been chosen from the PreferenceWindow. |
| [OnGUI](Unity.CodeEditor.IExternalCodeEditor.OnGUI.md) | Unity calls this method when it populates "Preferences/External Tools" in order to allow the code editor to generate necessary GUI. For example, when creating an an argument field for modifying the arguments sent to the code editor. |
| [OpenProject](Unity.CodeEditor.IExternalCodeEditor.OpenProject.md) | The external code editor needs to handle the request to open a file. |
| [SyncAll](Unity.CodeEditor.IExternalCodeEditor.SyncAll.md) | Unity calls this function during initialization in order to sync the Project. This is different from SyncIfNeeded in that it does not get a list of changes. |
| [SyncIfNeeded](Unity.CodeEditor.IExternalCodeEditor.SyncIfNeeded.md) | When you change Assets in Unity, this method for the current chosen instance of IExternalCodeEditor parses the new and changed Assets. |
| [TryGetInstallationForPath](Unity.CodeEditor.IExternalCodeEditor.TryGetInstallationForPath.md) | Unity stores the path of the chosen editor. An instance of IExternalCodeEditor can take responsibility for this path, by returning true when this method is being called. The out variable installation need to be constructed with the path and the name that should be shown in the "External Tools" code editor list. |
