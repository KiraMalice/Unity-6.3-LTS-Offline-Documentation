---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/InstantiateParameters-originalImmutable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/InstantiateParameters-originalImmutable.html"
source_sha256: f11679cd2e8883704040e99acf745c5d94941dc5eb79d77787a1f7133bf5dc0b
---

# [InstantiateParameters](InstantiateParameters.md).originalImmutable

## Declaration

```csharp
public bool originalImmutable;
```

### Description

It tells the InstantiateAsync if it's safe to do the serialization step async.

By default InstantiateAsync serializes all the data before returning and the only async part is the creation of the new objects. This is to avoid issues in the case that the object that we are cloning is modified or deleted.
If this flag is set, the serialization will also be async, allowing it to return way earlier.
