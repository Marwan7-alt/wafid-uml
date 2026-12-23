# International Students in Egypt - UML

## Class diagram
```mermaid
classDiagram
    class Student {
        +str name
        +str nationality
        +float percent
        +str major
    }
    class University {
        +str name
        +str city
        +list housing_areas
    }
    class Faculty {
        +str name
        +str major
        +float min_percent
        +accepts(student) bool
    }
    class Recommender {
        +list faculties
        +majors() list
        +recommend(student, limit) list
    }
    University "1" <-- "*" Faculty : belongs to
    Recommender "1" o-- "*" Faculty : loads
    Recommender ..> Student : uses
    Faculty ..> Student : checks
```

## Use case diagram
```mermaid
flowchart LR
    S([International Student])
    A([Admin])
    subgraph System
        U1((Enter percentage and major))
        U2((View top faculties))
        U3((View universities))
        U4((View housing areas))
        U5((Update admission data))
    end
    S --- U1
    S --- U2
    S --- U3
    S --- U4
    A --- U5
```
