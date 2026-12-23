---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WWWForm.AddField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WWWForm.AddField.html"
source_sha256: 3abc92d0929e8975a0a3d0b416d6277d42c8bd3e62dbd9aa52e1c6b652695b37
---

# [WWWForm](WWWForm.md).AddField

## Declaration

```csharp
public void AddField(string fieldName,
string value);
```

## Declaration

```csharp
public void AddField(string fieldName,
string value,
Encoding e);
```

### Description

Add a simple field to the form.

Adds field `fieldName` with a given string value.

---

## Declaration

```csharp
public void AddField(string fieldName,
int i);
```

### Description

Adds a simple field to the form.

Adds field `fieldName` with a given integer value. A conveinience for calling
AddField(fieldName, i.ToString).
