---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.html"
source_sha256: b07dea55aa9eb1490643487e200e8a1a6474479642299ea2197513c8c7592f49
---

# CodeEditor

class in
Unity.CodeEditor

## Declaration

```csharp

```

### Description

Handles interaction with the code editor.

### Static Properties

| Property | Description |
| --- | --- |
| [CurrentEditorPath](Unity.CodeEditor.CodeEditor.CurrentEditorPath.md) | The path to the external code editor that Unity uses used to open script assets. |
| [Editor](Unity.CodeEditor.CodeEditor.Editor.md) | A singleton instance of CodeEditor. The Unity Editor references this instance to handle code editor callbacks. |

### Properties

| Property | Description |
| --- | --- |
| [CurrentCodeEditor](Unity.CodeEditor.CodeEditor.CurrentCodeEditor.md) | Returns the current IExternalCodeEditor instance for the code editor. |
| [CurrentInstallation](Unity.CodeEditor.CodeEditor.CurrentInstallation.md) | Returns the current CodeEditor.Installation instance for the code editor. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCodeEditorForPath](Unity.CodeEditor.CodeEditor.GetCodeEditorForPath.md) | Each registered code editor package has an instance of IExternalCodeEditor. This method invokes IExternalCodeEditor.TryGetInstallationForPath on that instance. It returns the first instance that returns a valid installation. |
| [GetFoundScriptEditorPaths](Unity.CodeEditor.CodeEditor.GetFoundScriptEditorPaths.md) | Collects all installations from registered instances of IExternalCodeEditor. This is done using IExternalCodeEditor.Installations. |
| [GetInstallationForPath](Unity.CodeEditor.CodeEditor.GetInstallationForPath.md) | Each registered code editor package has an instance of IExternalCodeEditor. This method invokes IExternalCodeEditor.TryGetInstallationForPath on that instance. It finds the first instance that returns a valid installation, and returns the installation. |
| [SetCodeEditor](Unity.CodeEditor.CodeEditor.SetCodeEditor.md) | Sets the path to the code editor that Unity uses to open script assets. |

### Static Methods

| Method | Description |
| --- | --- |
| [OSOpenFile](Unity.CodeEditor.CodeEditor.OSOpenFile.md) | Open an application with a quoted string of arguments. |
| [ParseArgument](Unity.CodeEditor.CodeEditor.ParseArgument.md) | Parse a string using the rules defined under External Tools. |
| [QuoteForProcessStart](Unity.CodeEditor.CodeEditor.QuoteForProcessStart.md) | Quotes a string to pass to Process.Start as a single argument, and appends it to this string builder. |
| [Register](Unity.CodeEditor.CodeEditor.Register.md) | Register an instance of IExternalCodeEditor to use when populating Preferences/External Tools menu. Calls ref::Initialize if you select the instance. |
| [Unregister](Unity.CodeEditor.CodeEditor.Unregister.md) | Remove an instance of IExternalCodeEditor from the list of registered code editors. Calls ref::Initialize if you select the instance. |
