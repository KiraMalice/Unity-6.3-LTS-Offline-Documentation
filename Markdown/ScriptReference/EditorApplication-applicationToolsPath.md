---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication-applicationToolsPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication-applicationToolsPath.html"
source_sha256: 834a7c3428ff0ff6e34c56ec5f0a8db1c7d39139232b5270ccef2a971577aa5e
---

# [EditorApplication](EditorApplication.md).applicationToolsPath

## Declaration

```csharp
public static string applicationToolsPath;
```

### Description

Path to the Unity Editor Tools folder. (Read Only)

The Tools folder contains several executable items required by the Editor for building players and importing assets. On macOS, you can access the **Tools** folder from `applicationContentsPath + "/Helpers"`. However, on Windows and Linux, this path changes to `applicationContentsPath + "/Tools"`.  
  
Additional resources: [applicationPath](EditorApplication-applicationPath.md).
