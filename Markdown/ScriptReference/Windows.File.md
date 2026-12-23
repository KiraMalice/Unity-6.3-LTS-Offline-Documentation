---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.File.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.File.html"
source_sha256: b92917a363bb539931a0cb53f2d1908ec67c81b4c9e14bba4bdd5f24500e02f9
---

# File

class in
UnityEngine.Windows

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides static methods for file operations.

The UnityEngine.Windows.File class is available only for the Universal Windows Platform. It was recommended during the times in which the System.IO.File class was not available for the Universal Windows Platform. Now, the System.IO.File class is available for the Universal Windows Platform, and Unity recommends not using the UnityEngine.Windows.File class anymore, but the System.IO.File class instead.

### Static Methods

| Method | Description |
| --- | --- |
| [Delete](Windows.File.Delete.md) | Deletes the specified file. |
| [Exists](Windows.File.Exists.md) | Determines whether the specified file exists. |
| [ReadAllBytes](Windows.File.ReadAllBytes.md) | Opens a binary file, reads the contents of the file into a byte array, and then closes the file. |
| [WriteAllBytes](Windows.File.WriteAllBytes.md) | Creates a new file, writes the specified byte array to the file, and then closes the file. If the target file already exists, it is overwritten. |
