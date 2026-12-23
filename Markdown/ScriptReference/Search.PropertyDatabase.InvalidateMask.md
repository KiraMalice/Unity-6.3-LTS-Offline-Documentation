---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.InvalidateMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.InvalidateMask.html"
source_sha256: 1d4b8862de59fb434ac6b793685741435c6e8d0f49deef567a5a9682ab0fd340
---

# [PropertyDatabase](Search.PropertyDatabase.md).InvalidateMask

## Declaration

```csharp
public void InvalidateMask(ulong documentKeyMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| documentKeyMask | A document key mask. |

### Description

Invalidate all properties stored from multiple documents that match a document key mask.

This operation is slower than the simpler [PropertyDatabase.Invalidate](Search.PropertyDatabase.Invalidate.md) since we cannot rely on a binary search to find all keys that match the mask.

```csharp
// Store properties of multiple documents.
for (ulong i = 0; i < 10; ++i)
{
    for (var j = 0; j < 10; ++j)
        propertyDatabase.Store(i, PropertyDatabase.CreatePropertyHash($"prop{j}"), $"value{j}");
}
// Invalidate all documents that match any set bits of the mask.
ulong invalidatedDocumentMask = 2;
propertyDatabase.InvalidateMask(invalidatedDocumentMask);

// The invalidated documents can no longer be retrieved.
for (ulong i = 0; i < 10; ++i)
{
    if ((i & invalidatedDocumentMask) == 0)
        continue;
    if (propertyDatabase.TryLoad(i, out IEnumerable<object> invalidatedDocumentValues))
        Assert.Fail("TryLoad should have failed to retrieve the invalidated document values.");
}
```

Additional resources: [PropertyDatabase.CreateDocumentKey](Search.PropertyDatabase.CreateDocumentKey.md).
