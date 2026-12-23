---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAsset-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAsset-ctor.html"
source_sha256: dd33fcc0946b1ba1c0e06dcac25f3ff4aca743c402bbff18d29eb8ad0be2e098
---

# TextAsset Constructor

[Switch to Manual](../Manual/class-TextAsset.md "Go to TextAsset Component in the Manual")

## Declaration

```csharp
public TextAsset(string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text contents for the [TextAsset](TextAsset.md). |

### Description

Creates a new [TextAsset](TextAsset.md) with specified text contents.

This constructor creates a [TextAsset](TextAsset.md), not a plain text file. To save a [TextAsset](TextAsset.md) to disk using the [AssetDatabase](AssetDatabase.md) class, save the [TextAsset](TextAsset.md) with the .asset extension.

---

## Declaration

```csharp
public TextAsset(ReadOnlySpan<byte> bytes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bytes | The byte contents for the [TextAsset](TextAsset.md). |

### Description

Creates a new [TextAsset](TextAsset.md) with specified byte contents.

This constructor creates a [TextAsset](TextAsset.md), not a plain text file. To save a [TextAsset](TextAsset.md) to disk using the [AssetDatabase](AssetDatabase.md) class, save the [TextAsset](TextAsset.md) with the .asset extension.  
  
Use this form of the constructor to specify an arbitrary byte buffer to store in the TextAsset. Use the [TextAsset.bytes](TextAsset-bytes.md) property to access this data or use the [TextAsset.text](TextAsset-text.md) property to interpret the byte data as text.
