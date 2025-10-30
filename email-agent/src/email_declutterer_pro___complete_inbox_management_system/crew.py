import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task



from crewai_tools import CrewaiEnterpriseTools



@CrewBase
class EmailDecluttererProCompleteInboxManagementSystemCrew:
    """EmailDecluttererProCompleteInboxManagementSystem crew"""

    
    @agent
    def email_analysis_classification_specialist(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_gmail_fetch_emails",
                
            ],
        )

        
        return Agent(
            config=self.agents_config["email_analysis_classification_specialist"],
            
            
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def spam_promotional_filter_manager(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_gmail_fetch_emails",
                
            ],
        )

        
        return Agent(
            config=self.agents_config["spam_promotional_filter_manager"],
            
            
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def smart_response_generator(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_gmail_create_draft",
                
            ],
        )

        
        return Agent(
            config=self.agents_config["smart_response_generator"],
            
            
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def thread_organization_manager(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_gmail_fetch_emails",
                
            ],
        )

        
        return Agent(
            config=self.agents_config["thread_organization_manager"],
            
            
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def priority_vip_management_specialist(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_gmail_fetch_emails",
                
            ],
        )

        
        return Agent(
            config=self.agents_config["priority_vip_management_specialist"],
            
            
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def email_analytics_optimization_expert(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_gmail_fetch_emails",
                
            ],
        )

        
        return Agent(
            config=self.agents_config["email_analytics_optimization_expert"],
            
            
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def email_inbox_analysis(self) -> Task:
        return Task(
            config=self.tasks_config["email_inbox_analysis"],
            markdown=False,
            
            
        )
    
    @task
    def spam_promotional_email_filtering(self) -> Task:
        return Task(
            config=self.tasks_config["spam_promotional_email_filtering"],
            markdown=False,
            
            
        )
    
    @task
    def priority_inbox_organization(self) -> Task:
        return Task(
            config=self.tasks_config["priority_inbox_organization"],
            markdown=False,
            
            
        )
    
    @task
    def thread_management_organization(self) -> Task:
        return Task(
            config=self.tasks_config["thread_management_organization"],
            markdown=False,
            
            
        )
    
    @task
    def smart_response_generation(self) -> Task:
        return Task(
            config=self.tasks_config["smart_response_generation"],
            markdown=False,
            
            
        )
    
    @task
    def email_analytics_performance_report(self) -> Task:
        return Task(
            config=self.tasks_config["email_analytics_performance_report"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the EmailDecluttererProCompleteInboxManagementSystem crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )

    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)
