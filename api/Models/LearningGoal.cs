using System.ComponentModel.DataAnnotations;

namespace LearningGoalsApi.Models;

public enum GoalStatus { Planned, InProgress, Learned }

public record LearningGoal
{
    public Guid Id { get; init; } = Guid.NewGuid();
    public string Title { get; init; } = string.Empty;
    public string Description { get; init; } = string.Empty;
    public GoalStatus Status { get; init; } = GoalStatus.Planned;
    public int Priority { get; init; } = 3;
    public DateTime CreatedAt { get; init; } = DateTime.UtcNow;
    public DateTime UpdatedAt { get; init; } = DateTime.UtcNow;
}

public record CreateGoalRequest(
    [Required][MaxLength(200)] string Title,
    string? Description,
    GoalStatus Status = GoalStatus.Planned,
    [Range(1, 5)] int Priority = 3
);

public record UpdateGoalRequest(
    [MaxLength(200)] string? Title,
    string? Description,
    GoalStatus? Status,
    [Range(1, 5)] int? Priority
);
