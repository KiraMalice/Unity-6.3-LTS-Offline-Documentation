---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPathPart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPathPart.html"
source_sha256: 83686b0f5bc7503e442b2bd6c89906955c14376d3fc5be3dca9101b1a4dd0be4
---

# PropertyPathPart

struct in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

A [PropertyPathPart](Unity.Properties.PropertyPathPart.md) represents a single element of the path.

[PropertyPathPartKind.Name](Unity.Properties.PropertyPathPartKind.Name.md) -> ".{name}"
[PropertyPathPartKind.Index](Unity.Properties.PropertyPathPartKind.Index.md) -> "[{index}]"
[PropertyPathPartKind.Key](Unity.Properties.PropertyPathPartKind.Key.md) -> "[{key}]"

### Properties

| Property | Description |
| --- | --- |
| [Index](Unity.Properties.PropertyPathPart.Index.md) | The Index of the part. This will only be set when using PropertyPathPartKind.Index |
| [IsIndex](Unity.Properties.PropertyPathPart.IsIndex.md) | Returns true if the part is PropertyPathPartKind.Index. |
| [IsKey](Unity.Properties.PropertyPathPart.IsKey.md) | Returns true if the part is PropertyPathPartKind.Key. |
| [IsName](Unity.Properties.PropertyPathPart.IsName.md) | Returns true if the part is PropertyPathPartKind.Name. |
| [Key](Unity.Properties.PropertyPathPart.Key.md) | The Key of the part. This will only be set when using PropertyPathPartKind.Key |
| [Kind](Unity.Properties.PropertyPathPart.Kind.md) | The PropertyPathPartKind for this path. This determines how algorithms will resolve the path. |
| [Name](Unity.Properties.PropertyPathPart.Name.md) | The Name of the part. This will only be set when using PropertyPathPartKind.Name |

### Constructors

| Constructor | Description |
| --- | --- |
| [PropertyPathPart](Unity.Properties.PropertyPathPart-ctor.md) | Initializes a new PropertyPathPart with the specified name. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Unity.Properties.PropertyPathPart.Equals.md) | Indicates whether this instance and a specified object are equal. |
