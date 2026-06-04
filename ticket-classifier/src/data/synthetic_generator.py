"""
Synthetic Customer Support Ticket Data Generator

Generates realistic customer support tickets with varied language patterns,
emotional expressions, and customer contexts for training ML models.
"""

import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import logging

logger = logging.getLogger(__name__)


class SyntheticTicketGenerator:
    """
    Generates realistic customer support tickets with varied language patterns,
    emotional expressions, and customer contexts for training ML models.
    """

    def __init__(self):
        self.categories = [
            'Technical Issues', 'Billing', 'Feature Requests',
            'Account Access', 'Bug Reports', 'Refunds'
        ]

        # Customer tier affects urgency and language formality
        self.customer_tiers = ['Free', 'Basic', 'Premium', 'Enterprise']
        self.tier_weights = [0.4, 0.3, 0.2, 0.1]  # Distribution of customer tiers

        # Sentiment affects urgency scoring
        self.sentiments = ['positive', 'neutral', 'negative', 'very_negative']

        # Templates for each category with varying complexity and emotions
        self.templates = {
            'Technical Issues': [
                "Hi, I'm having trouble with {technical_issue}. {emotion_tech} Can you help?",
                "{greeting} The {feature} isn't working properly. {technical_detail} {urgency_phrase}",
                "URGENT: {technical_issue} is down and affecting {impact}. {business_impact}",
                "Hello, whenever I try to {action}, I get {error_message}. This started {timeframe}.",
                "{technical_issue} has been {problem_duration}. {frustration_level} Please fix ASAP.",
                "Good {time_of_day}, the system shows {error_symptom}. {additional_context}",
                "API returning {error_code}. {technical_detail} Need immediate assistance.",
                "Dashboard not loading for {duration}. {business_impact} {escalation_request}"
            ],

            'Billing': [
                "Hi, I was charged ${amount} but I {billing_context}. Can you explain?",
                "My invoice shows {billing_issue}. {emotion_billing} Please review my account.",
                "BILLING ERROR: {billing_problem}. {payment_history} Need refund immediately.",
                "Hello, I need help understanding {billing_question} on my statement.",
                "{greeting} There's a discrepancy in {billing_period} billing. {amount_concern}",
                "Automatic payment failed but {payment_context}. {account_status_concern}",
                "Why was I charged for {service} when {billing_context}? {emotion_billing}",
                "Invoice #{invoice_number} incorrect. {billing_detail} Please adjust."
            ],

            'Feature Requests': [
                "Hi! Would love to see {feature_idea} added to {product_area}. {benefit_explanation}",
                "{greeting} Can you add {requested_feature}? {use_case} would be amazing!",
                "Feature request: {feature_description}. {business_justification} {timeline_hope}",
                "Hello, many users want {popular_feature}. {competitive_mention} Please consider!",
                "Would it be possible to {feature_action}? {workflow_improvement} Thanks!",
                "Suggestion: {feature_improvement} would help with {pain_point}. {enthusiasm}",
                "Please add {integration_request}. {efficiency_gain} This would save hours!",
                "Enhancement idea: {ui_improvement}. {user_experience_benefit} Much needed!"
            ],

            'Account Access': [
                "Can't log into my account. {access_problem} {last_successful_login}",
                "LOCKED OUT: {access_issue} and I need access for {urgent_reason}. Help!",
                "Password reset isn't working. {reset_attempts} {access_urgency}",
                "Hello, I {account_context} and now can't access anything. {business_impact}",
                "{greeting} Two-factor auth {2fa_issue}. {device_context} Please assist.",
                "Account suspended but {context_explanation}. {innocence_claim} Please review.",
                "Email changed and lost access. {verification_problem} {identity_proof}",
                "API keys not working. {integration_broken} {production_impact}"
            ],

            'Bug Reports': [
                "Found a bug in {bug_location}. {bug_description} {reproduction_steps}",
                "BUG: {bug_summary} when {trigger_condition}. {error_details}",
                "Something's broken with {feature_name}. {bug_behavior} {expected_behavior}",
                "Critical bug: {severe_issue} causing {impact}. {steps_to_reproduce}",
                "{browser_context} {bug_description} {frequency} Please investigate.",
                "Mobile app {mobile_bug} on {device_info}. {crash_details}",
                "Data inconsistency: {data_issue} showing {incorrect_values}. {business_concern}",
                "UI glitch: {visual_bug} in {page_location}. {screenshot_reference}"
            ],

            'Refunds': [
                "I'd like a refund for {refund_reason}. {purchase_context} {payment_method}",
                "REFUND REQUEST: {service_dissatisfaction} {refund_justification}",
                "Hello, need refund for {billing_period} due to {valid_reason}. {account_details}",
                "Requesting refund because {problem_description}. {resolution_attempts}",
                "{greeting} Cancel subscription and refund {refund_amount}. {cancellation_reason}",
                "Double charged for {duplicate_charge}. {payment_evidence} Need immediate refund.",
                "Service didn't work as promised. {expectation_vs_reality} Refund please.",
                "Accidental purchase of {wrong_item}. {mistake_explanation} Can you reverse?"
            ]
        }

        # Context variables for template filling
        self.context_vars = {
            'technical_issue': [
                'the login system', 'file uploads', 'data sync', 'the mobile app',
                'email notifications', 'the dashboard', 'API endpoints', 'report generation',
                'user permissions', 'database connections', 'SSL certificates', 'load balancing'
            ],

            'emotion_tech': [
                "It's really frustrating!", "This is urgent for our business.",
                "Been trying for hours.", "Really need this fixed today.",
                "Getting worried about our project.", "This is blocking our entire team."
            ],

            'billing_issue': [
                'duplicate charges', 'incorrect amount', 'missing credits', 'wrong plan pricing',
                'unexpected fees', 'failed payment processing', 'subscription errors', 'tax discrepancies'
            ],

            'feature_idea': [
                'dark mode', 'bulk operations', 'advanced filtering', 'custom dashboards',
                'API webhooks', 'SSO integration', 'mobile notifications', 'data export options',
                'team collaboration tools', 'automated workflows', 'custom fields', 'role-based permissions'
            ],

            'bug_description': [
                'crashes when clicking save', 'shows incorrect data', 'throws error message',
                "doesn't respond to input", 'displays formatting issues', 'loads infinitely',
                'loses data on refresh', 'breaks on mobile devices'
            ]
        }

    def generate_realistic_content(self, category: str, customer_tier: str, sentiment: str) -> Tuple[str, int]:
        """Generate a realistic ticket with content and urgency score."""
        template = random.choice(self.templates[category])

        # Fill template with contextual variables
        content = self._fill_template(template, category)

        # Add customer context and emotion based on tier and sentiment
        content = self._add_customer_context(content, customer_tier, sentiment)

        # Calculate urgency score (1-10)
        urgency = self._calculate_urgency(content, category, customer_tier, sentiment)

        return content, urgency

    def _fill_template(self, template: str, category: str) -> str:
        """Fill template placeholders with contextual variables."""
        # Define common variables
        common_vars = {
            'greeting': random.choice(['Hi', 'Hello', 'Good morning', 'Hey there']),
            'amount': random.randint(10, 500),
            'timeframe': random.choice(['yesterday', 'this morning', 'last week', 'a few days ago']),
            'time_of_day': random.choice(['morning', 'afternoon', 'evening']),
            'duration': random.choice(['2 hours', '30 minutes', 'all day', 'since yesterday'])
        }

        # Category-specific variables
        if category == 'Technical Issues':
            common_vars.update({
                'technical_issue': random.choice(self.context_vars['technical_issue']),
                'emotion_tech': random.choice(self.context_vars['emotion_tech']),
                'feature': random.choice(['dashboard', 'API', 'mobile app', 'reporting system']),
                'technical_detail': random.choice([
                    'Getting 500 error codes.', 'Page won\'t load properly.',
                    'Data isn\'t syncing.', 'Buttons not responding.'
                ]),
                'urgency_phrase': random.choice([
                    'This is blocking our workflow.', 'Need urgent assistance.',
                    'Please prioritize this.', 'Critical for our business.'
                ])
            })

        # Fill template with available variables
        try:
            content = template.format(**{k: v for k, v in common_vars.items()
                                      if '{' + k + '}' in template})
        except KeyError:
            # If template has unfilled placeholders, use original template
            content = template

        return content

    def _add_customer_context(self, content: str, tier: str, sentiment: str) -> str:
        """Add customer tier and sentiment-specific language."""

        # Enterprise customers tend to be more formal and business-focused
        if tier == 'Enterprise':
            if random.random() < 0.3:  # 30% chance to add business context
                business_addons = [
                    " This is affecting our SLA commitments.",
                    " Our enterprise agreement includes priority support.",
                    " This impacts multiple departments.",
                    " We need this resolved within our contracted timeframe."
                ]
                content += random.choice(business_addons)

        # Add emotional context based on sentiment
        if sentiment == 'very_negative':
            negative_addons = [
                " I'm extremely frustrated with this situation.",
                " This is completely unacceptable.",
                " I'm considering switching providers.",
                " This has been going on for too long!",
                " I NEED this fixed immediately!"
            ]
            if random.random() < 0.4:
                content += random.choice(negative_addons)

        elif sentiment == 'positive':
            positive_addons = [
                " Thanks in advance for your help!",
                " I appreciate your assistance with this.",
                " Love the product overall, just need help here.",
                " Keep up the great work otherwise!"
            ]
            if random.random() < 0.3:
                content += random.choice(positive_addons)

        return content

    def _calculate_urgency(self, content: str, category: str, tier: str, sentiment: str) -> int:
        """Calculate urgency score from 1-10 based on multiple factors."""

        base_urgency = {
            'Technical Issues': 6,
            'Bug Reports': 7,
            'Account Access': 8,
            'Billing': 5,
            'Refunds': 4,
            'Feature Requests': 2
        }

        urgency = base_urgency[category]

        # Customer tier adjustment
        tier_modifier = {
            'Free': -1,
            'Basic': 0,
            'Premium': 1,
            'Enterprise': 2
        }
        urgency += tier_modifier[tier]

        # Sentiment adjustment
        sentiment_modifier = {
            'positive': -1,
            'neutral': 0,
            'negative': 1,
            'very_negative': 2
        }
        urgency += sentiment_modifier[sentiment]

        # Keyword-based urgency boost
        urgent_keywords = [
            'urgent', 'emergency', 'critical', 'asap', 'immediately', 'production',
            'down', 'broken', 'not working', 'error', 'blocked', 'stuck'
        ]

        content_lower = content.lower()
        keyword_boost = sum(1 for keyword in urgent_keywords if keyword in content_lower)
        urgency += min(keyword_boost, 3)  # Max 3 points from keywords

        # Caps lock indicates urgency
        if any(word.isupper() and len(word) > 3 for word in content.split()):
            urgency += 1

        # Business impact keywords
        business_keywords = ['revenue', 'client', 'customer', 'deadline', 'sla', 'contract']
        if any(keyword in content_lower for keyword in business_keywords):
            urgency += 1

        # Ensure urgency is within bounds
        return max(1, min(10, urgency))

    def generate_dataset(self, num_tickets: int = 10000) -> pd.DataFrame:
        """Generate a complete dataset of synthetic support tickets."""

        logger.info(f"Generating {num_tickets} synthetic tickets...")

        tickets = []

        for i in range(num_tickets):
            # Randomly select category, customer tier, and sentiment
            category = random.choice(self.categories)
            tier = random.choices(self.customer_tiers, weights=self.tier_weights)[0]

            # Sentiment distribution varies by category
            if category in ['Bug Reports', 'Technical Issues']:
                sentiment_weights = [0.1, 0.3, 0.4, 0.2]  # More negative for technical issues
            elif category == 'Feature Requests':
                sentiment_weights = [0.4, 0.4, 0.2, 0.0]  # More positive for requests
            else:
                sentiment_weights = [0.2, 0.4, 0.3, 0.1]  # Balanced

            sentiment = random.choices(self.sentiments, weights=sentiment_weights)[0]

            # Generate ticket content and urgency
            content, urgency = self.generate_realistic_content(category, tier, sentiment)

            # Create timestamp (simulate tickets over last 30 days)
            days_ago = random.randint(0, 30)
            hours_ago = random.randint(0, 23)
            timestamp = datetime.now() - timedelta(days=days_ago, hours=hours_ago)

            ticket = {
                'ticket_id': f'TIC-{10000 + i}',
                'content': content,
                'category': category,
                'customer_tier': tier,
                'urgency_score': urgency,
                'sentiment': sentiment,
                'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                'resolved': random.choice([True, False]) if days_ago > 0 else False
            }

            tickets.append(ticket)

            # Progress indicator
            if (i + 1) % 1000 == 0:
                logger.info(f"Generated {i + 1}/{num_tickets} tickets...")

        df = pd.DataFrame(tickets)

        # Add some edge cases and ambiguous tickets (5% of dataset)
        edge_cases = self._generate_edge_cases(int(num_tickets * 0.05))
        df = pd.concat([df, pd.DataFrame(edge_cases)], ignore_index=True)

        logger.info(f"Generated {len(df)} total tickets including edge cases")

        return df

    def _generate_edge_cases(self, num_cases: int) -> List[Dict]:
        """Generate edge cases and ambiguous tickets for robust model training."""

        edge_cases = []

        ambiguous_templates = [
            # Could be billing or refund
            "I was charged but I want my money back. The service didn't work as expected.",

            # Could be technical issue or bug report
            "The system isn't working right when I try to use it. Something's definitely wrong.",

            # Could be feature request or technical issue
            "Why can't I do bulk operations? This should be basic functionality.",

            # Could be account access or technical issue
            "I can't get into my account, the page keeps timing out.",

            # Very short tickets
            "Help!",
            "Not working",
            "Fix please",

            # Mixed categories
            "I can't login (account issue) and when I do get in, the billing page crashes (bug). Also, can you add dark mode? (feature request)",

            # Sarcastic/emotional
            "Oh great, another 'maintenance window' that breaks everything. When will this be fixed?",

            # Non-English mixed in
            "Hola, mi cuenta no funciona. Can you help me access my dashboard?",
        ]

        for i in range(num_cases):
            if i < len(ambiguous_templates):
                content = ambiguous_templates[i]
            else:
                content = random.choice(ambiguous_templates)

            # Assign random category (these are intentionally ambiguous)
            category = random.choice(self.categories)
            tier = random.choice(self.customer_tiers)
            sentiment = random.choice(self.sentiments)
            urgency = random.randint(1, 10)  # Random urgency for edge cases

            timestamp = (datetime.now() - timedelta(days=random.randint(0, 30))).strftime('%Y-%m-%d %H:%M:%S')

            edge_case = {
                'ticket_id': f'EDG-{20000 + i}',
                'content': content,
                'category': category,
                'customer_tier': tier,
                'urgency_score': urgency,
                'sentiment': sentiment,
                'timestamp': timestamp,
                'resolved': random.choice([True, False]),
                'is_edge_case': True
            }

            edge_cases.append(edge_case)

        return edge_cases

    def save_dataset(self, df: pd.DataFrame, filepath: str = 'data/synthetic/tickets.csv'):
        """Save the generated dataset to CSV."""
        import os
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        df.to_csv(filepath, index=False)
        logger.info(f"Dataset saved to {filepath}")
        logger.info(f"Total tickets: {len(df)}")
        logger.info(f"Categories distribution:")
        logger.info(df['category'].value_counts())
        logger.info(f"Customer tier distribution:")
        logger.info(df['customer_tier'].value_counts())
        logger.info(f"Urgency score distribution:")
        logger.info(df['urgency_score'].value_counts().sort_index())


def main():
    """Main function for standalone execution."""
    import argparse

    parser = argparse.ArgumentParser(description="Generate synthetic ticket dataset")
    parser.add_argument("--num-tickets", type=int, default=10000, help="Number of tickets to generate")
    parser.add_argument("--output", default="data/synthetic/tickets.csv", help="Output file path")

    args = parser.parse_args()

    generator = SyntheticTicketGenerator()
    dataset = generator.generate_dataset(num_tickets=args.num_tickets)
    generator.save_dataset(dataset, args.output)

    print(f"\n✅ Successfully generated {len(dataset)} synthetic tickets!")
    print("Dataset includes realistic language patterns, emotional expressions, and edge cases.")
    print("Ready for machine learning model training!")


if __name__ == "__main__":
    main()