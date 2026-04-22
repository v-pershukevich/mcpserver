using LearningGoalsApi.Models;
using LearningGoalsApi.Services;
using Microsoft.AspNetCore.Mvc;

namespace LearningGoalsApi.Controllers;

[ApiController]
[Route("api/goals")]
public class GoalsController(LearningGoalService service) : ControllerBase
{
    [HttpGet]
    [ProducesResponseType<IEnumerable<LearningGoal>>(StatusCodes.Status200OK)]
    public ActionResult<IEnumerable<LearningGoal>> GetAll() =>
        Ok(service.GetAll());

    [HttpGet("{id:guid}")]
    [ProducesResponseType<LearningGoal>(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public ActionResult<LearningGoal> GetById(Guid id)
    {
        var goal = service.GetById(id);
        return goal is null ? NotFound() : Ok(goal);
    }

    [HttpPost]
    [ProducesResponseType<LearningGoal>(StatusCodes.Status201Created)]
    [ProducesResponseType(StatusCodes.Status400BadRequest)]
    public ActionResult<LearningGoal> Create(CreateGoalRequest request)
    {
        var goal = service.Create(request);
        return CreatedAtAction(nameof(GetById), new { id = goal.Id }, goal);
    }

    [HttpPut("{id:guid}")]
    [ProducesResponseType<LearningGoal>(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status400BadRequest)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public ActionResult<LearningGoal> Update(Guid id, UpdateGoalRequest request)
    {
        var goal = service.Update(id, request);
        return goal is null ? NotFound() : Ok(goal);
    }

    [HttpDelete("{id:guid}")]
    [ProducesResponseType(StatusCodes.Status204NoContent)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public ActionResult Delete(Guid id) =>
        service.Delete(id) ? NoContent() : NotFound();
}
