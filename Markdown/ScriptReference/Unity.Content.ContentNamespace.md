---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Content.ContentNamespace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Content.ContentNamespace.html"
source_sha256: 9c120e1b7f9b95869cb3c80ea506bf528dd8f84926791bcbfc1161e365685430
---

# ContentNamespace

struct in
Unity.Content

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides functionality for grouping loaded Archive files into separate namespaces.

You can use the [ContentNamespace.Default](Unity.Content.ContentNamespace.Default.md) namespace, or create your own custom namespace with [ContentNamespace.GetOrCreateNamespace](Unity.Content.ContentNamespace.GetOrCreateNamespace.md).  
  
 **Note:** A ContentNamespace name must contain only alphanumeric characters and can't be longer than 16 characters.  
  
 Additional resources: [ArchiveFileInterface.MountAsync](Unity.IO.Archive.ArchiveFileInterface.MountAsync.md).

### Static Properties

| Property | Description |
| --- | --- |
| [Default](Unity.Content.ContentNamespace.Default.md) | Default ContentNamespace object. |

### Properties

| Property | Description |
| --- | --- |
| [IsValid](Unity.Content.ContentNamespace.IsValid.md) | Indicates whether the ContentNamespace still exists. |

### Public Methods

| Method | Description |
| --- | --- |
| [Delete](Unity.Content.ContentNamespace.Delete.md) | Destroys the specified ContentNamespace object. |
| [GetName](Unity.Content.ContentNamespace.GetName.md) | Retrieves the name of the ContentNamespace. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAll](Unity.Content.ContentNamespace.GetAll.md) | Retrieves all existing ContentNamespace objects. |
| [GetOrCreateNamespace](Unity.Content.ContentNamespace.GetOrCreateNamespace.md) | Retrieves or creates the ContentNamespace if it doesn't exist. |
