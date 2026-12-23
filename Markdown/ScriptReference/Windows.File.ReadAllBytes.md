---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.File.ReadAllBytes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.File.ReadAllBytes.html"
source_sha256: bb77faa6b2440027304a82f9b666c199b77e13bb8701f6bdc19ee6dd8c040d04
---

# [File](Windows.File.md).ReadAllBytes

## Declaration

```csharp
public static byte[] ReadAllBytes(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Complete path of the file to open for reading. |

### Returns

**byte[]**
Managed array of bytes of the complete file content.

### Description

Opens a binary file, reads the contents of the file into a byte array, and then closes the file.

If the file is not found, the function returns an empty array of bytes ( size=0 ).

```csharp
var filePath = "path_to_your_file/yourfile.dat";

// Check if the file exists
if (File.Exists(filePath))
{
    // Read the entire file into a byte array
    var fileData = File.ReadAllBytes(filePath);

    // Output the size of the file
    Debug.Log($"File size: {fileData.Length} bytes");
}
else
{
    Debug.LogError($"File not found at path: {filePath}");
}
```
