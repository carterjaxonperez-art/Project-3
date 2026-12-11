# Capital Decision Lab: From Corporate Valuation to Portfolio Decisions

*Integrating Corporate Finance, Investment Management, and Generative AI*

*OpenAI Codex assisted with source inspection, software development, testing, and drafting. The student retains ownership of the analysis and final decisions following independent review. This project is educational and does not constitute investment advice.*

## Moving Beyond Traditional Valuation

A valuation is the starting point of an investment decision, not the final answer. Although a discounted cash flow model can estimate a company's intrinsic value, an investment committee must also consider position sizing, funding sources, downside exposure, and portfolio constraints. An attractive standalone investment does not necessarily represent an appropriate addition to a portfolio.

Capital Decision Lab was developed to bridge this gap by integrating corporate finance, investment management, and generative AI into a unified decision-support system. Its objective is to produce transparent, reproducible, and financially defensible analysis rather than an automated stock recommendation.

## Integrating Corporate Finance and Investment Management

Capital Decision Lab builds upon two previously developed financial analysis projects. The corporate finance component incorporates a Tesla valuation model, including operating forecasts, scenario analysis, and discounted cash flow calculations. The investment management component incorporates historical benchmark calculations, portfolio construction, and investment mandate constraints.

The integration establishes a material cross-component dependency. Corporate valuation outputs directly inform portfolio risk calculations, meaning changes in valuation assumptions can influence downside exposure, available risk capacity, and potential position sizing.

The corporate model begins with reported historical operating results and develops proposed forecasts for revenue growth, operating margins, capital expenditures, and working capital. These operating drivers are converted into unlevered free cash flow and discounted using the weighted average cost of capital (WACC).

Bear, base, and bull scenarios allow the analyst to evaluate how different assumptions influence estimated intrinsic value. These estimates remain conditional on data quality, forecast methodology, terminal value, and an accurate enterprise-to-equity value reconciliation.

## Portfolio Construction and Risk Management

The investment component consumes the bear-case implied valuation return from the corporate finance model. This downside estimate is combined with stress assumptions for existing portfolio holdings and the asset funding a potential investment.

The illustrative portfolio consists of 40% BIL and 60% VT. Under a proposed scenario in which VT declines by 10% and BIL experiences no loss, the existing portfolio experiences a 6% stress loss.

The allocation framework incorporates proposed constraints, including a maximum position size, minimum liquidity reserve, and total portfolio stress-loss budget.

A controlled test using synthetic inputs demonstrates that an attractive standalone valuation can still be restricted by portfolio-level risk constraints. This reinforces a fundamental investment principle: potential returns must be evaluated alongside downside exposure, risk capacity, and investment mandate compliance.

## Generative AI and Human Oversight

Generative AI is designed to perform a substantive analytical function rather than simply summarize financial outputs.

The AI assumption challenger interprets supplied financial evidence and proposes bounded changes to operating assumptions. Responses must follow a structured schema, identify supporting sources, include exact evidence excerpts, and satisfy numerical and parameter validation checks.

The analyst must independently review the evidence before approving any proposed adjustment. Once approved, deterministic financial functions recalculate valuation and portfolio outputs.

This approach establishes a controlled connection between qualitative financial interpretation and quantitative financial analysis. It also emphasizes human-in-the-loop decision-making, assumption challenging, and model-risk management.

Automated validation cannot guarantee source authenticity or accurate financial interpretation. Therefore, independent human verification remains essential, and final decision authority belongs to the analyst.

## Model Validation and Limitations

During development, comparing retained Tesla financial inputs with the company's annual filing identified material discrepancies. The retained share count represented a dated shares-outstanding figure rather than a verified diluted share count appropriate for the valuation date. Additionally, the historical dataset contained a research and development expense figure that differed from the annual filing.

These findings demonstrate the importance of data lineage, source reconciliation, temporal consistency, and independent verification.

Additional limitations include verification of the retained $354.72 historical share price, forecast discounting alignment, enterprise-to-equity value reconciliation, portfolio look-through exposure, liquidity, and turnover.

Although automated testing provides evidence of specific system functionality, passing tests does not independently establish financial validity. A genuine human-reviewed AI challenge, an independently authored locked prediction, and clean-environment reproducibility remain outstanding.

## Investment Committee Recommendation

**Investment Action: DEFER**

Maintain a 0% Tesla allocation within the illustrative portfolio until a defensible intrinsic valuation, acceptable downside exposure, and mandate-compliant position size can be established.

**System Decision-Use Verdict: REVISE**

Retain the integrated analytical architecture while correcting material financial, technical, and governance deficiencies before approving the system for decision use.

These decisions are intentionally independent. A reliable analytical system does not guarantee an attractive investment opportunity, and an attractive investment opportunity does not justify approving an inadequately validated system.

## Future Development and Monitoring

Future development should prioritize independently reconciled financial inputs, consistent valuation timing, expanded mandate coverage, sensitivity analysis, failure-mode testing, and documented AI validation.

The system should be reassessed following new financial filings, market price updates, material changes in operating assumptions, or changes in portfolio risk exposure. Decision use should be suspended whenever critical inputs are missing, validation fails, or investment mandate constraints are violated.

## Conclusion

Capital Decision Lab demonstrates how corporate valuation, portfolio construction, generative AI, and financial governance can be integrated into a unified decision-support framework.

The project's central lesson is that effective financial analysis requires more than calculating an estimated share price. It requires understanding assumptions, evaluating portfolio-level consequences, establishing risk boundaries, and independently validating results.

The ultimate objective is a transparent, reproducible, and financially defensible decision that an analyst can explain to an investment committee, even when the appropriate recommendation is to defer action.

*Capital Decision Lab remains an educational prototype and is not approved for live investment decision use.*
