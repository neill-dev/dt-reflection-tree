```mermaid
graph TD
    %% The Flow
    START([START]) --> A1_OPEN[Axis 1: Friction Source?]
    
    A1_OPEN --> A1_D1{Route}
    A1_D1 -->|External Friction| A1_Q_EXT[Q: Reaction to External?]
    A1_D1 -->|Internal Friction| A1_Q_INT[Q: Handling Internal?]
    
    A1_Q_EXT --> A1_D2{Signal Check}
    A1_Q_INT --> A1_D2
    
    A1_D2 -->|State: External| A1_R_EXT[Reflection: Surviving Turbulence]
    A1_D2 -->|State: Internal| A1_R_INT[Reflection: Agency & Steering]
    
    A1_R_EXT --> BRIDGE_1_2((Bridge 1-2))
    A1_R_INT --> BRIDGE_1_2
    
    BRIDGE_1_2 --> A2_OPEN[Axis 2: Interaction Theme?]
    
    A2_OPEN --> A2_D1{Route}
    A2_D1 -->|Helping/Equal| A2_Q_CONTRIB[Q: How effort felt?]
    A2_D1 -->|Needed Help/Overlooked| A2_Q_ENTITLE[Q: Core frustration?]
    
    A2_Q_CONTRIB --> A2_D2{Signal Check}
    A2_Q_ENTITLE --> A2_D2
    
    A2_D2 -->|State: Contribution| A2_R_CONTRIB[Reflection: Value of Giving]
    A2_D2 -->|State: Entitlement| A2_R_ENTITLE[Reflection: Validating Fairness]
    
    A2_R_CONTRIB --> BRIDGE_2_3((Bridge 2-3))
    A2_R_ENTITLE --> BRIDGE_2_3
    
    BRIDGE_2_3 --> A3_OPEN[Axis 3: Center of Stress?]
    
    A3_OPEN --> A3_D1{Route}
    A3_D1 -->|Just Me| A3_Q_SELF[Q: Broader team goals?]
    A3_D1 -->|Team/Client| A3_Q_ALTRO[Q: Holding weight for others?]
    
    A3_Q_SELF --> A3_D2{Signal Check}
    A3_Q_ALTRO --> A3_D2
    
    A3_D2 -->|State: Self-Centric| A3_R_SELF[Reflection: Expanding Radius]
    A3_D2 -->|State: Altrocentric| A3_R_ALTRO[Reflection: True Leadership]
    
    A3_R_SELF --> SUMMARY[Summary: Synthesis of Path]
    A3_R_ALTRO --> SUMMARY
    
    SUMMARY --> END([END])
```