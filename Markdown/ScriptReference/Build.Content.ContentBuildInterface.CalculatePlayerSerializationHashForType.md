---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ContentBuildInterface.CalculatePlayerSerializationHashForType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ContentBuildInterface.CalculatePlayerSerializationHashForType.html"
source_sha256: 11ff801e7135217233744f9c3177fe1336c4a6b49ff28f22ad201f003bc65048
---

# [ContentBuildInterface](Build.Content.ContentBuildInterface.md).CalculatePlayerSerializationHashForType

## Declaration

```csharp
public static Hash128 CalculatePlayerSerializationHashForType(Type type,
Build.Player.TypeDB typeDB);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of the object. |
| typeDB | The user script TypeDB for the player. |

### Returns

**Hash128**
The unique hash for a type's serialized layout.

### Description

Returns a unique hash for a given type's serialized layout.

Passing in null will provide a hash for the serialized layout of the type as it exists in the editor, passing in a valid [TypeDB](Build.Player.TypeDB.md) for a player will provide a hash for the layout as it exists in the player.  
  
Internal use only. See note on [ContentBuildInterface](Build.Content.ContentBuildInterface.md).
