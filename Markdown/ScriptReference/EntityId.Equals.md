---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EntityId.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EntityId.Equals.html"
source_sha256: 1f5d536565aaf6f208b73460129acb6338c82691882c68309fddaa05b52923cf
---

# [EntityId](EntityId.md).Equals

## Declaration

```csharp
public bool Equals(object obj);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The object to compare with this EntityId. Non-EntityId values always return false. |

### Returns

**bool**
True if the object is an EntityId and equals this instance; otherwise, false.

### Description

Determines whether the specified object is equal to this EntityId.

---

## Declaration

```csharp
public bool Equals(EntityId other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The EntityId to compare with this EntityId. |

### Returns

**bool**
True if the EntityIds are equal; otherwise, false.

### Description

Determines whether the specified EntityId is equal to this EntityId.

---

## Declaration

```csharp
public bool Equals(int other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The integer value to compare with this EntityId. |

### Returns

**bool**
True if the integer representation equals this EntityId; otherwise, false.

### Description

Determines whether the specified integer value is equal to this EntityId.

This overload exists so that code that still contains object identifiers in integers keeps working. Compare `EntityId` values with each other where possible.
