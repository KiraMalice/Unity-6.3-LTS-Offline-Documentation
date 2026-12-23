---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.OSOpenFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.OSOpenFile.html"
source_sha256: d4682bcd8821946ae27d2d96f62b7fd7931640cea33358b6060713d0220d7627
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).OSOpenFile

## Declaration

```csharp
public static bool OSOpenFile(string appPath,
string arguments);
```

### Parameters

| Parameter | Description |
| --- | --- |
| appPath | The absolute path of the application to open. |
| arguments | The arguments to be passed to the application. You must make sure any paths are quoted correctly for the current platform. |

### Description

Open an application with a quoted string of arguments.

This method is useful if you want to write a custom tool in the Unity Editor which launches a local application with arguments. The Unity Editor passes this request to the operating system's native support for opening applications.
Note: Because the path and parameters you supply are passed directly on to the OS, you must ensure they are correctly quoted for the current platform. You can use [Application.platform](Application-platform.md) to detect the current platform.
