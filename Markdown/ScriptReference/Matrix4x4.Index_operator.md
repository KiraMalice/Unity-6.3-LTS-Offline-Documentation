---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Matrix4x4.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Matrix4x4.Index_operator.html"
source_sha256: 57eb4d1fbe7ad26b3953c855992ce387402326a815f3fd2113da4bc06b2c2fea
---

# [Matrix4x4](Matrix4x4.md).this[int,int]

## Declaration

```csharp
public float this[int,int];
```

### Description

Access element at [row, column].

Both `row` and `column` must be from 0 to 3 inclusive. A matrix is 4x4 array
of numbers, and you can access the individual elements using this function.  
  
Note the standard math notation - row is the first index.

---

## Declaration

```csharp
public float this[int];
```

### Description

Access element at sequential index (0..15 inclusive).

A matrix is 4x4 array of numbers (16 numbers in total). You can access
the individual elements using "flattened" index with this.
The `index` is `row+column*4`.
