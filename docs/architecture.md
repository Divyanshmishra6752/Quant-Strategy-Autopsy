# Architecture

```mermaid
flowchart TD
    A[CSV OHLCV] --> B[Loader and Validator]
    B --> C[Strategy Signals]
    C --> D[Execution Model]
    D --> E[Backtester]
    E --> F[Metrics and Trade Log]
    F --> G[Parameter Sensitivity]
    F --> H[Regime Analysis]
    F --> I[Monte Carlo]
    F --> J[Walk Forward]
    G --> K[Autopsy Engine]
    H --> K
    I --> K
    J --> K
    K --> L[Reports and Streamlit]
```
