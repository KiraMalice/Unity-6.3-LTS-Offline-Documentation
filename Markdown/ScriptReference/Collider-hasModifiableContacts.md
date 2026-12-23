---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-hasModifiableContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-hasModifiableContacts.html"
source_sha256: c39a7a61ffb26fc5c6960a8fe6ad4adcf307826223a281e785198f6f3e0dcebb
---

# [Collider](Collider.md).hasModifiableContacts

## Declaration

```csharp
public bool hasModifiableContacts;
```

### Description

Specify whether this Collider's contacts are modifiable or not.

All pairs with Colliders that have this flag set will be available to scripts via Physics.ContactModifyEvent.  
  
Note that pairs are only notified to scripts as long as the corresponding bodies are awake. Once they fall asleep, there will no longer be any notification for such pairs.
