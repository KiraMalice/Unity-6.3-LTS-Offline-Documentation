---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GlobalObjectId.GetGlobalObjectIdsSlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GlobalObjectId.GetGlobalObjectIdsSlow.html"
source_sha256: 045c2a5537d9db6e02236373dd24633dfbc54b8bbe83cc609f79cfa7cb3e6e30
---

# [GlobalObjectId](GlobalObjectId.md).GetGlobalObjectIdsSlow

## Declaration

```csharp
public static void GetGlobalObjectIdsSlow(Object[] objects,
out GlobalObjectId[] outputIdentifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objects | Array of objects to obtain unique identifiers for. |
| outputIdentifiers | Array of `GlobalObjectId` objects to write to. |

### Description

Creates an array of unique object identifiers based on an array of objects.

For each item in `objects`, this method obtains its unique `GlobalObjectId` and writes it to the corresponding element in `outputIdentifiers`. Both arrays must be the same size.  
  
This method is slow. Use it sparingly and avoid making multiple calls.  
  
Additional resources: [GlobalObjectId.GetGlobalObjectIdSlow](GlobalObjectId.GetGlobalObjectIdSlow.md), [Object.GetInstanceID](Object.GetInstanceID.md)

---

## Declaration

```csharp
Obsolete 


public static void GetGlobalObjectIdsSlow(int[] instanceIds,
out GlobalObjectId[] outputIdentifiers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| outputIdentifiers | Array of `GlobalObjectId` objects to write to. |
| instanceIds | Array of instance IDs of the objects to obtain unique identifiers for. |

### Description

Creates an array of unique object identifiers based on an array of instance IDs.

For each object identified by an item in `instanceIds`, this method obtains the unique `GlobalObjectId` and writes it to the corresponding element in `outputIdentifiers`. Both arrays must be the same size.  
  
This method is slow. Use it sparingly and avoid making multiple calls.  
  
Additional resources: [GlobalObjectId.GetGlobalObjectIdSlow](GlobalObjectId.GetGlobalObjectIdSlow.md), [Object.GetInstanceID](Object.GetInstanceID.md)
