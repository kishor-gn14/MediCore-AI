import logging
from sentence_transformers import CrossEncoder
from app.config import config

logger = logging.getLogger(__name__)

class HallucinationDetector:
    def __init__(self):
        logger.info("Loading NLI model: %s", config.NLI_MODEL)
        self.model     = CrossEncoder(config.NLI_MODEL)
        self.threshold = config.HALLUCINATION_THRESHOLD

    def check(self, response: str, context: str) -> tuple[float, bool]:
        if not context or not response:
            return 0.85, False
        sentences = [s.strip() for s in context.split(".") if len(s.strip()) > 20][:8]
        if not sentences:
            return 0.85, False
        try:
            scores = self.model.predict([(s, response[:500]) for s in sentences])
            confidence = float(max(scores[:, 2] if scores.ndim == 2 else scores))
            flagged    = confidence < self.threshold
            if flagged:
                logger.warning("Hallucination flagged — confidence %.3f", confidence)
            return confidence, flagged
        except Exception as e:
            logger.error("Hallucination check failed: %s", e)
            return 0.7, False

hallucination_detector = HallucinationDetector()