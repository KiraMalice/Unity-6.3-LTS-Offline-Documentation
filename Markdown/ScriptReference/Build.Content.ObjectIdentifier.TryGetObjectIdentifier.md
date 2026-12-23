---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.ObjectIdentifier.TryGetObjectIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.ObjectIdentifier.TryGetObjectIdentifier.html"
source_sha256: 9cc6855c65d8113da0268ccfaf67045dcd42e7b5b4a7427e7ab8ad2179942b22
---

# [ObjectIdentifier](Build.Content.ObjectIdentifier.md).TryGetObjectIdentifier

## Declaration

```csharp
public static bool TryGetObjectIdentifier(Object targetObject,
out Build.Content.ObjectIdentifier objectId);
```

## Declaration

```csharp
public static bool TryGetObjectIdentifier(int instanceID,
out Build.Content.ObjectIdentifier objectId);
```

### Description

Tries to convert a persistent Object into an ObjectIdentifier.

Returns false if it was not possible. This can happen if the Object is is a Scene Object, or was not loaded from and Object on disk.
