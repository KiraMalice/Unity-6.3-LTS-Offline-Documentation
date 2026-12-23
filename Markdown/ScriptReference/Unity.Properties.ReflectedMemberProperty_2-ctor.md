---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ReflectedMemberProperty_2-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ReflectedMemberProperty_2-ctor.html"
source_sha256: e129302fd345b4b9de364fbe93d50eb92e63d07caafd08f4c9203b7458aa8c78
---

# ReflectedMemberProperty<T0,T1> Constructor

## Declaration

```csharp
public ReflectedMemberProperty<T0,T1>(FieldInfo info,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| info | The system reflection field info. |
| name | Use this name property--this might override the MemberInfo name |

### Description

Initializes a new ReflectedMemberProperty\_2 instance for the specified FieldInfo.

---

## Declaration

```csharp
public ReflectedMemberProperty<T0,T1>(PropertyInfo info,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| info | The system reflection property info. |
| name | Use this name property--this might override the MemberInfo name |

### Description

Initializes a new ReflectedMemberProperty\_2 instance for the specified PropertyInfo.
