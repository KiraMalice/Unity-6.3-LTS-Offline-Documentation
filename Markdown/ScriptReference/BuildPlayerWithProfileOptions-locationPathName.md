---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuildPlayerWithProfileOptions-locationPathName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuildPlayerWithProfileOptions-locationPathName.html"
source_sha256: e83e9018acc896c9958416732b89e1e5a62d106159db4bd4f1b756d48f9bf928
---

# [BuildPlayerWithProfileOptions](BuildPlayerWithProfileOptions.md).locationPathName

## Declaration

```csharp
public string locationPathName;
```

### Description

The path where the application will be built.

The path you specify must end with the correct extension for the file format you will build. This path won't be changed by Unity. Set the file format using [EditorUserBuildSettings.buildAppBundle](EditorUserBuildSettings-buildAppBundle.md).

- If your file is an Android Package, end `locationPathName` with `.apk`.
- If your file is an Android App Bundle, end `locationPathName` with `.aab`.

Additional resources: [EditorUserBuildSettings.GetBuildLocation](EditorUserBuildSettings.GetBuildLocation.md), [Build path requirements for target platforms](../Manual/build-path-requirements.md).
