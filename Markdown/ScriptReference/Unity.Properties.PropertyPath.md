---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.PropertyPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.PropertyPath.html"
source_sha256: 44329bedb69e0a1722d2039834a7d99ea3eb857c0f69abee7d9bab2872f5af67
---

# PropertyPath

struct in
Unity.Properties

/

Implemented in:[UnityEngine.PropertiesModule](UnityEngine.PropertiesModule.md)

## Declaration

```csharp

```

### Description

A [PropertyPath](Unity.Properties.PropertyPath.md) is used to store a reference to a single property within a tree.

The path is stored as an array of parts and can be easily queried for algorithms.

### Properties

| Property | Description |
| --- | --- |
| [IsEmpty](Unity.Properties.PropertyPath.IsEmpty.md) | Gets if there is any part contained in the PropertyPath. |
| [Length](Unity.Properties.PropertyPath.Length.md) | Gets the number of parts contained in the PropertyPath. |
| [this[int]](Unity.Properties.PropertyPath.Index_operator.md) | Gets the PropertyPathPart at the given index. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PropertyPath](Unity.Properties.PropertyPath-ctor.md) | Initializes a new instance of the PropertyPath based on the given property string. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Unity.Properties.PropertyPath.Equals.md) | Indicates whether this instance and a specified object are equal. |

### Static Methods

| Method | Description |
| --- | --- |
| [AppendIndex](Unity.Properties.PropertyPath.AppendIndex.md) | Returns a new PropertyPath combining the given PropertyPath and an index-type PropertyPathPart. |
| [AppendKey](Unity.Properties.PropertyPath.AppendKey.md) | Returns a new PropertyPath combining the given PropertyPath and an key-type PropertyPathPart. |
| [AppendName](Unity.Properties.PropertyPath.AppendName.md) | Returns a new PropertyPath combining the given PropertyPath and an name-type PropertyPathPart. |
| [AppendPart](Unity.Properties.PropertyPath.AppendPart.md) | Returns a new PropertyPath combining the given PropertyPath and PropertyPathPart. |
| [AppendProperty](Unity.Properties.PropertyPath.AppendProperty.md) | Returns a new PropertyPath combining the given PropertyPath and a PropertyPathPart whose type will be based on the property interfaces. |
| [Combine](Unity.Properties.PropertyPath.Combine.md) | Returns a new PropertyPath combining the parts of the two given PropertyPath. |
| [FromIndex](Unity.Properties.PropertyPath.FromIndex.md) | Returns a new PropertyPath from the provided index. |
| [FromKey](Unity.Properties.PropertyPath.FromKey.md) | Returns a new PropertyPath from the provided key. |
| [FromName](Unity.Properties.PropertyPath.FromName.md) | Returns a new PropertyPath from the provided name. |
| [FromPart](Unity.Properties.PropertyPath.FromPart.md) | Returns a new PropertyPath from the provided PropertyPathPart. |
| [Pop](Unity.Properties.PropertyPath.Pop.md) | Returns a new PropertyPath that will not include the last PropertyPathPart. |
| [SubPath](Unity.Properties.PropertyPath.SubPath.md) | Returns a new PropertyPath containing the PropertyPathPart starting at the given start index. |
