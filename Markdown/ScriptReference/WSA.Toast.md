---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Toast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Toast.html"
source_sha256: e4afb0cd7283248cb176a027baea59882f2bc1d9712a283c23a37423c19a2592
---

# Toast

class in
UnityEngine.WSA

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a toast notification in Windows Store Apps.

Application must be declared "Toast capable" in manifest for toast notifications to work.

### Properties

| Property | Description |
| --- | --- |
| [activated](WSA.Toast-activated.md) | true if toast was activated by user. |
| [arguments](WSA.Toast-arguments.md) | Arguments to be passed for application when toast notification is activated. |
| [dismissed](WSA.Toast-dismissed.md) | true if toast notification was dismissed (for any reason). |
| [dismissedByUser](WSA.Toast-dismissedByUser.md) | true if toast notification was explicitly dismissed by user. |

### Public Methods

| Method | Description |
| --- | --- |
| [Hide](WSA.Toast.Hide.md) | Hide displayed toast notification. |
| [Show](WSA.Toast.Show.md) | Show toast notification. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](WSA.Toast.Create.md) | Create toast notification. |
| [GetTemplate](WSA.Toast.GetTemplate.md) | Get template XML for toast notification. |
