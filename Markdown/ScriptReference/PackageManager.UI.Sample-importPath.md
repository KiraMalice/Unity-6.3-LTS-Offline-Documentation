---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.UI.Sample-importPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.UI.Sample-importPath.html"
source_sha256: a92c1134596a2fae112444d73e04fa65435cd8cec68b82e13db8940891f1f1f5
---

# [Sample](PackageManager.UI.Sample.md).importPath

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public string importPath;
```

### Description

The full path to where the sample will be imported, under the project assets folder.

It is in the form of `Project Full Path/Assets/Samples/Package Display Name/Package Version/Sample Display Name/`. If the sample is an asset package (a .unitypackage file), this value is ignored during import.
